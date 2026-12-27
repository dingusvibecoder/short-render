import React from 'react';
import {Composition} from 'remotion';
import {Dodge} from './dodge/Full';
export const Root: React.FC = () => <Composition id="Dodge" component={Dodge} width={1080} height={1920} fps={30} durationInFrames={432} />;
