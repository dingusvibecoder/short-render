import React from 'react';
import {Composition} from 'remotion';
import {ExBcar} from './ex-bcar/Full';
export const Root: React.FC = () => <Composition id="ExBcar" component={ExBcar} width={1080} height={1920} fps={30} durationInFrames={1101} />;
