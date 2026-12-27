import React from 'react';
import {Composition} from 'remotion';
import {Door} from './door/Full';
export const Root: React.FC = () => <Composition id="Door" component={Door} width={1080} height={1920} fps={30} durationInFrames={438} />;
